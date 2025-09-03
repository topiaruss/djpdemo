# Demo Integration Package

This package demonstrates how the three independent demo packages can work together:

- **demo-persons**: Person management with generic relationships
- **demo-properties**: Address management  
- **demo-vehicles**: Vehicle management

## Purpose

The integration package serves as a higher-level layer that:
1. Combines all three packages in a single Django project
2. Demonstrates how GenericForeignKey relationships work across packages
3. Provides integration testing to ensure packages work together correctly

## Key Design Principles

- **Lower-level packages are completely independent** - They have no knowledge of each other
- **Integration happens at the higher level** - This package knows about all three packages
- **Generic relationships enable loose coupling** - Person model can work with any model type
- **DJP hooks manage the integration** - Clean separation of concerns

## Testing

Run integration tests to verify all packages work together:

```bash
cd packages/demo-integration
uv run python -m pytest tests/ -v
```

## Architecture

```
demo-integration/          # Integration layer (knows about all packages)
├── demo-persons/         # Independent package (knows about nothing else)
├── demo-properties/      # Independent package (knows about nothing else)  
└── demo-vehicles/        # Independent package (knows about nothing else)
```

This demonstrates the principle of **dependency inversion** - high-level modules don't depend on low-level modules, both depend on abstractions.
